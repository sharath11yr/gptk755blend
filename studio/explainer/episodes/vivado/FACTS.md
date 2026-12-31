# Vivado course: facts from the maker's manuals (2026.2, read 31 Dec 2026). Texts are at docs.amd.com
- UG973: since 2026.1 tiers Basic / Core / Pro (yearly) and Enterprise / Gold. No start without a valid licence file, also for Basic. Full and no-charge licences last one year.
- Basic: all 7-series chips (Artix-7 too), Linux and Windows. Simulator XSIM limited to 50 K instances. ILA in the code: yes, up to 5 probes, each max 1024 BIT WIDE (width, not depth); System ILA and IBERT: NOT in Basic. Debug insertion ("Set Up Debug", mark_debug flow): NOT in Basic -> teach the ILA from the IP catalog. System ILA, RQS, Intelligent Design Runs: not in Basic. Vivado Lab Edition needs no licence.
- Systems: Windows 11 24H2 / 25H2, Ubuntu 22.04 / 24.04 / 26.04, RHEL, Alma, Rocky, SUSE. Default folder C:\\AMDDesignTools (no spaces in the path).
- Installer: AMD Unified Installer 2026.2 web installer -> Next -> account -> Download and Install Now -> product Vivado -> devices (only 7 Series is enough) -> I Agree -> folder -> summary -> Install. Cable drivers: option on Windows, on Linux run install_drivers as root afterwards.
- Licence: xilinx.com licensing page -> product -> Generate Node-Locked License -> host ID -> mail with .lic -> Vivado License Manager, Load License (or XILINXD_LICENSE_FILE).
- Windows of the program are drawn new by us (no copied pictures of the manual).
