# Nodavia roadmap

These are planned milestones. Each includes the result needed to close it.

## 1. Define the lease contract

Specify offer, accept, renew, withdraw and expire events. Replay duplicate and out-of-order events and show that a stale offer never creates a lease.

## 2. Build a Linux simulator

Run one synthetic device against a test queue, disconnect mid-job and recover without starting a second job. No GPU or cluster credentials should be required.

## 3. Prove voluntary GPU sharing

Compare the simulator with a Linux workstation. Record the time from withdrawal to local availability, memory pressure and behavior when the scheduler disappears.

[Project home](README.md)
