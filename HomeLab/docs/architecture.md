# Network Architecture

A high-level overview of how the homelab network is structured.

## Physical Setup

Three single-board computers mounted on a custom 3D-printed rack:

```
┌─────────────────────────────────────────┐
│              3D-Printed Rack            │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │  Raspberry Pi 4B (4 GB)         │    │
│  │  → Tailscale, NullWatch         │    │
│  └─────────────────────────────────┘    │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │  NanoPi R2C Plus (128 GB SSD)   │    │
│  │  → Vaultwarden, NPM, Samba      │    │
│  └─────────────────────────────────┘    │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │  Raspberry Pi Zero 2 W          │    │
│  │  → Pi-hole                      │    │
│  └─────────────────────────────────┘    │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │  RPi Pico 2 (on standoffs)      │    │
│  └─────────────────────────────────┘    │
│                                         │
└─────────────────────────────────────────┘
```

## Network Topology

```
                    ┌──────────┐
                    │ Internet │
                    └────┬─────┘
                         │
                    ┌────┴─────┐
                    │  Router  │
                    │ (CGNAT)  │
                    └────┬─────┘
                         │
              ┌──────────┼──────────┐
              │          │          │
         ┌────┴───┐ ┌────┴───┐ ┌───┴────┐
         │ RPi 4B │ │ NanoPi │ │RPi Zero│
         └────┬───┘ └────┬───┘ └───┬────┘
              │          │         │
         Tailscale   Docker    Pi-hole
         NullWatch   ├─ Vaultwarden
                     ├─ NPM
                     └─ Samba
```

## Remote Access

The network is behind **CGNAT** — there is no public IP, so no ports are exposed to the internet.

Remote access is handled entirely through **Tailscale**, which creates an encrypted WireGuard tunnel that bypasses NAT without requiring port forwarding or dynamic DNS.
