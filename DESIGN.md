# Nodavia · Read the design

Start with the lease proposal below. The first milestone is a written contract and a simulator. There is no binary, container image or installer.

## How it works

### Offer

The owner selects a GPU and a sharing window. The proposed connector reports a device identity, measured free memory and the age of that measurement.

### Admit

The scheduler checks the request against a fresh offer. A device can have one owner at a time. An expired offer cannot admit a job.

### Return

The workstation can withdraw its offer. The scheduler stops new assignments and records whether the current lease drained or expired.

## Example

A workstation offers an idle GPU for a batch job. When an artist opens a local renderer, the connector stops accepting work, drains the current lease and reports the GPU unavailable. This is the intended behavior. There is no agent to install yet.

## Design references

[Kubernetes device plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins/) · [Kueue](https://kueue.sigs.k8s.io/) · [Prometheus](https://prometheus.io/)

[Roadmap](ROADMAP.md) · [Project home](README.md)

## Lease contract

An offer has a device ID and a strictly increasing generation. An accepted offer adds one lease ID. The generation distinguishes a delayed message from a new offer for the same GPU. Each device starts offline and keeps the last generation when it returns offline.

| Starting state | Event | Result |
| --- | --- | --- |
| Offline | Newer offer | Available |
| Available | Accept a nonempty lease | Busy |
| Available | Withdraw or expire | Offline |
| Busy | Repeat the same acceptance or renew | Busy |
| Busy | Withdraw or expire | Draining |
| Busy or draining | Owner confirms release | Offline |

Reject events from stale generations and events from a different owner. A rejection leaves the previous state intact. During draining, reject new offers and renewals until the workstation confirms the old work has stopped. A missed heartbeat alone cannot prove that a GPU is free.

[Replay the example sequences](docs/lease.csv) with `make verify-all` using Python 3.11 or later. Each row describes an input and the expected response. The examples cover normal withdrawal, an expired offer and a lost connection. They test a model of the proposal. They do not measure scheduling or GPU performance.

## Restart without double booking

Before acknowledging a transition, atomically persist the device ID, highest generation, state and lease ID together. Serialize updates per device. A rejected event leaves that record untouched. On restart, read the record before processing messages.

- An offline or available GPU returns offline. Retain the generation so delayed offers and acceptances cannot revive the old window.
- A busy or draining GPU returns draining with the same generation and lease ID. Wait for the matching release before considering a newer offer.
- If an enrolled device has no trustworthy record, quarantine it until its history is reconciled. Only a newly enrolled identity starts at generation zero.

In the [restart example](docs/lease.csv), generation 8 expires on restart. Job D at generation 9 survives two restarts as a draining lease. Generation 10 becomes available only after the matching release. Restart rows give the expected generation and owner after recovery. The test replays serialized records in memory. It does not test disk durability.

## Open design questions

- How should a workstation preserve its generation across reinstallations?
- Which measurements should make an offer expire early?
- How should an owner bound the drain time of a job that cannot checkpoint?
