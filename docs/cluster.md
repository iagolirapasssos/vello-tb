# Using another computer, a server or a cluster

There are two ways. An **executable** takes one study to the cluster and brings its results back, with no page open. Or the page stays open and **borrows the cores** of the other computers.

## An executable with the study inside

In the tab **Cluster**, choose the system (Linux, Windows or Mac; Intel, AMD or ARM), the cores, and press **Generate the executable**. You get a folder in a zip:

| File | What it is |
|---|---|
| `vellotb` or `vellotb.exe` | the program: the same numbers as the page, with nothing to install |
| `study.yaml` | your study. It is text: change it as you like |
| `run.sh`, `run.bat` or `run.command` | runs the study with the cores that you chose |
| `job.slurm`, `job.pbs` | ready job scripts for the two usual queues |
| `connect-to-page` | instead of running the study, lends the cores to the page |

The results come in a folder: CSV tables, JSON, HDF5, the paper in LaTeX, the atoms in XYZ, and `results.vellotb`, which opens in the page with all its charts and figures (**Study**, **Project file**, **Open a project**).

### Options in the terminal

```bash
./vellotb run study.yaml --cores 16                      # threads of this computer
./vellotb run study.yaml --set kspace.mesh=[24,24,1]     # change any part of the study
./vellotb check study.yaml                               # what it will do, without running
./vellotb bench                                          # how fast this computer is
./vellotb help
```

| Option | |
|---|---|
| `--cores N` (`--threads`, `-n`) | threads. Without it: what the queue gave, or every core |
| `--out FOLDER`, `--formats csv,h5,...` | where the results go, and which files |
| `--set PATH=VALUE` | as often as needed; good for arrays of jobs: `--set structure.build.width=$SLURM_ARRAY_TASK_ID` |
| `--job NAME`, `--ranks N`, `--rank K` | copies that work together on one study |
| `--meet FOLDER` | a folder that all of them see, to find each other (`~/.vellotb`) |
| `--host`, `--address`, `--port`, `--token` | the network |
| `--wait N` | start only when N cores are together |

### Slurm, PBS, LSF, SGE and mpirun

Start one copy on each node and they find each other: the first one plans, the others calculate.

```bash
#!/bin/bash
#SBATCH --nodes=4 --ntasks-per-node=1 --cpus-per-task=64
srun ./vellotb run study.yaml
```

The queue says how many copies and cores there are. Without a queue, give the numbers yourself: `--job mine --ranks 4 --rank 0` on the first, `--rank 1` on the second, and so on.

`tb-cluster.mjs`, in the same tab, is the same program for computers with Node.js 18 or newer: write `node tb-cluster.mjs` where this page says `./vellotb`.

## Lending the cores to the page

1. Run `./vellotb` (or `node tb-cluster.mjs`) on the other computer. It prints one line with an address and a token.
2. Paste that line in the tab **Cluster** and press **Connect**.

If the browser asks whether the page may reach devices of the local network, allow it: that is how a page talks to a program on your computer.

**A server far away.** A page opened by https may only talk to the same computer or to another https address, so bring the server to you with a tunnel, then connect to `127.0.0.1:7071`:

```bash
ssh -L 7071:127.0.0.1:7071 user@server      # and there: ./vellotb
```

**Many computers.** Let the first one listen to the network, and make the others join it with the line that it prints:

```bash
./vellotb --host 0.0.0.0                                 # the first
./vellotb join http://FIRST:7071 --token TOKEN           # each of the others
```

Computers may come and go: the jobs of one that leaves are done by the others.

## Security

- The program listens only to its own computer unless you say `--host`, or copies of it run together as one job.
- Every request needs the token, and only the pages in its list may ask.
- It receives numbers and names (atoms, model, k-points) and never code. Studies that use your own VelloScript functions run in the browser.
- Traffic is plain HTTP. On a network that you do not trust, use the ssh tunnel.
