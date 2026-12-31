# Nodavia

Nodavia is a proposed connector that lets a workstation offer spare GPU time to a Kubernetes queue and take it back when local work resumes.

[![Design proposal](https://img.shields.io/badge/status-Design%20proposal-24334a?style=for-the-badge)](ROADMAP.md)
[![Guide](https://img.shields.io/badge/guide-read-155e75?style=for-the-badge)](https://tekmora.github.io/nodavia/)
[![EUPL 1.2](https://img.shields.io/badge/license-EUPL%201.2-485475?style=for-the-badge)](LICENSE)

<picture>
  <source media="(max-width: 600px)" srcset="docs/assets/readme-phone.png">
  <img src="docs/assets/readme.png" width="100%" alt="nodavia — workstation GPU sharing. A violet star chart traces a route from a workstation to a cluster.">
</picture>

**[Read the design](DESIGN.md)** · [Roadmap](ROADMAP.md) · [Contribute](CONTRIBUTING.md)

## Start here

Read the [lease proposal](DESIGN.md) and [example sequences](docs/lease.csv). With Python 3.11 or later and Make, run the contract examples locally.

```sh
make verify-all
```

There is no workstation agent or installer yet.

## Example

A workstation offers an idle GPU for a batch job. When an artist opens a local renderer, the connector stops accepting work, drains the current lease and reports the GPU unavailable. This is the intended behavior. There is no agent to install yet.

## Related projects

[Kubernetes device plugins](https://kubernetes.io/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins/) · [Kueue](https://kueue.sigs.k8s.io/) · [Prometheus](https://prometheus.io/)

## Name

Nodavia (noh-DAH-vee-ah) combines node and via, a route from a workstation to a queue.

## License

[European Union Public Licence 1.2](LICENSE)

The four illustrations in `docs/assets/` come from [Lineamentum](https://github.com/plurano/lineamentum) and use [EUPL-1.2](LICENSES/EUPL-1.2.txt). The licence excludes project names and logos.
