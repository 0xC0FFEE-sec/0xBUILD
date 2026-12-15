# Services

A breakdown of each service running on the homelab, what it does, and why it was chosen.

## Tailscale — Remote Access

**Runs on:** Raspberry Pi 4B  
**What it does:** Creates a secure, encrypted tunnel to access the home network from anywhere.

**Why Tailscale over WireGuard/PiVPN:**  
Tailscale uses WireGuard under the hood but removes the manual configuration overhead — no need to manage keys, open ports, or configure dynamic DNS. Since the network is behind CGNAT (no public IP), Tailscale's relay infrastructure handles NAT traversal automatically.

## Vaultwarden — Password Manager

**Runs on:** NanoPi R2C Plus (128 GB SSD)  
**What it does:** A self-hosted, Bitwarden-compatible password manager. All credentials are stored locally, not on a third-party cloud.

**Why self-hosted:**  
Full control over where credentials are stored. The NanoPi's SSD provides persistent, reliable storage for the encrypted vault. Runs as a Docker container for easy updates and isolation.

## Nginx Proxy Manager — Reverse Proxy

**Runs on:** NanoPi R2C Plus  
**What it does:** Routes internal traffic to the correct service using readable domain names (e.g., `service.lan`) and provides HTTPS with a local wildcard certificate.

**Why a reverse proxy:**  
Without it, every service would only be reachable by IP and port number. NPM adds human-readable internal URLs and encrypts traffic on the LAN — not strictly necessary, but good practice.

## Pi-hole — DNS Filtering

**Runs on:** Raspberry Pi Zero 2 W  
**What it does:** Acts as the network's DNS server, blocking ads and trackers at the DNS level before they reach any device.

**Why Pi-hole:**  
Lightweight enough to run on the smallest SBC in the rack. Blocks unwanted traffic network-wide without installing anything on individual devices. Tailscale's DNS override points to Pi-hole, so filtering works even when connecting remotely.

## Samba — File Sharing

**Runs on:** NanoPi R2C Plus  
**What it does:** Provides network file sharing via SMB, allowing devices on the LAN to read and write to the NanoPi's SSD.

**Why Samba:**  
Simple, well-supported, works natively with Windows and Linux. Used for shared storage accessible from any device on the network.

## NullWatch — Monitoring Bot

**Runs on:** Raspberry Pi 4B  
**What it does:** A custom Telegram bot that reports real-time status of all three servers — CPU, RAM, disk, uptime, and service health — via SSH.

**Why a Telegram bot over a web dashboard:**  
A dashboard requires a web server, authentication, and a frontend. A Telegram bot gives instant, mobile-friendly monitoring with zero infrastructure overhead. One message shows the state of the entire homelab.

The bot is under active development. See the [nullwatch/](../nullwatch/) folder for the source code.
