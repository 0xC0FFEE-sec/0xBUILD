# 0xBUILD
 
A collection of personal projects — hardware builds, 3D printing, self-hosted infrastructure, and DIY electronics.
 
Each folder is a standalone project with its own documentation, code (where applicable), and design files.
 
## Projects
 
| Project | Description | Status |
|---------|-------------|--------|
| [homelab](./homelab/) | Self-hosted home infrastructure on a 3D-printed rack with single-board computers | ✅ Active |
 
## Roadmap

### Quick Fixes
- [ ] Clean up residual config references in `bot.py` (already moved to `config.py`)
- [ ] Update service aliases on server-1

### Docker Management (🐳)
- [ ] List running containers with version info
- [ ] Check for image updates (compare local vs latest available)

### Monitoring & Scheduling (📊)
- [ ] Scheduled status reports (requires a task scheduler)
- [ ] Interactive service update flow via Telegram:
  - Notify when a service update is available
  - Wait for admin approval before proceeding
  - Stop the service (with notification)
  - Apply the update
  - Restart the service (with confirmation message)

### CVE Tracking (🛡️)
- [ ] Search known vulnerabilities (searchsploit-style lookup)
- [ ] Recent CVE journal filtered by installed services

### Automation (Background)
- [ ] Telegram alert when a service goes down (with logging)
- [ ] Weekly automated maintenance with notifications
- [ ] Interactive system update flow via Telegram:
  - Notify when package updates are available across all monitored servers
  - Wait for admin approval before proceeding
  - Apply updates (with completion notification)

### Future Ideas
- [ ] Integration with a self-hosted wiki/notes platform (under evaluation)


## About

I build things to understand how they work.
 
These projects are part of my hands-on learning process in cybersecurity, networking, and embedded systems. Everything here is documented as I go — mistakes included.
 
## License
 
This repository is licensed under the [MIT License](./LICENSE).
 
