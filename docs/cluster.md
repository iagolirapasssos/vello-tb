# Using another computer, a server or a cluster

The page can send its jobs to other computers. The browser then only draws.

1. In the tab **Cluster**, download `tb-cluster.mjs`. The other computer needs only Node.js 18 or newer.
2. Run it there: `node tb-cluster.mjs`. It prints one line with an address and a token.
3. Paste that line in the tab **Cluster** and press **Connect**.

If the browser asks whether the page may reach devices of the local network, allow it: that is how a page talks to a program on your computer.

**A server far away.** A page opened by https may only talk to the same computer or to another https address, so bring the server to you with a tunnel, then connect to `127.0.0.1:7071`:

```bash
ssh -L 7071:127.0.0.1:7071 user@server      # and there: node tb-cluster.mjs
```

**Many computers.** Let the first one listen to the network, and make the others join it with the line that it prints:

```bash
node tb-cluster.mjs --host 0.0.0.0                                 # the first
node tb-cluster.mjs join http://FIRST:7071 --token TOKEN           # each of the others
```

With Slurm, the `join` line goes in a job script: `srun --ntasks-per-node=1 node tb-cluster.mjs join ...`. Computers may come and go: the jobs of one that leaves are done by the others.

Options: `--port`, `--cores`, `--token` (or the variable `VELLOTB_TOKEN`; otherwise it changes each time), `--origin https://my.site` for a copy of the page hosted elsewhere.

## Security

- The program listens only to its own computer unless you say `--host`.
- Every request needs the token, and only the pages in its list may ask.
- It receives numbers and names (atoms, model, k-points) and never code. Studies that use your own VelloScript functions run in the browser.
- Traffic is plain HTTP. On a network that you do not trust, use the ssh tunnel.
