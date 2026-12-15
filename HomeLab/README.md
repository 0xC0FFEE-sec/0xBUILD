# Homelab

A self-hosted home infrastructure running on three single-board computers, mounted on a fully 3D-printed rack.

## Overview

The goal of this project is to build and maintain a personal network infrastructure with full control over services, data, and security — without relying on third-party cloud providers for critical functions.

## Hardware

| Device | Role |
|--------|------|
| Raspberry Pi 4B (4 GB) | Remote access, monitoring |
| NanoPi R2C Plus (128 GB SSD) | Password management, reverse proxy, file sharing |
| Raspberry Pi Zero 2 W | DNS filtering |

The rack is entirely 3D-printed and designed to hold SBCs in vertical slots.

## Services

| Service | Purpose | Runs on |
|---------|---------|---------|
| Tailscale | Secure remote access to the home network | RPi 4B |
| NullWatch | Custom Telegram bot for real-time server monitoring | RPi 4B |
| Vaultwarden | Self-hosted password manager (Bitwarden-compatible) | NanoPi |
| Nginx Proxy Manager | Reverse proxy with HTTPS for internal services | NanoPi |
| Samba | Network file sharing | NanoPi |
| Pi-hole | DNS-level ad and tracker blocking | RPi Zero 2 W |

For a detailed explanation of each service and the reasoning behind the choices, see [docs/services.md](./docs/services.md).

## Architecture

For a high-level view of how the network is structured, see [docs/architecture.md](./docs/architecture.md).

## NullWatch

NullWatch is a custom Telegram bot written in Python that monitors all three nodes in real time — CPU, RAM, disk usage, uptime, and service status.

See the [nullwatch/](./nullwatch/) folder for the source code and setup instructions.

## 3D-Printed Rack

The rack was designed and printed on a Creality Ender-3 V3 KE. STL files will be available in the [stl/](./stl/) folder.

## Status

This project is active. The core infrastructure is operational. NullWatch is under active development with new features planned.
