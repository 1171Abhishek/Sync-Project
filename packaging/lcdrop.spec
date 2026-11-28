Name:           lcdrop
Version:        0.0.11
Release:        1%{?dist}
Summary:        Seamless Linux and Android continuity daemon

License:        GPL-3.0
URL:            https://github.com/1171Abhishek/Sync-Project

Requires:       wl-clipboard
Requires:       xclip
Requires:       libnotify
Requires:       xdg-utils
Recommends:     nautilus-python

# Disable automatic debuginfo package generation since Go manages its own binaries
%global debug_package %{nil}

%description
LCDrop is a high-speed, lightweight Linux and Android continuity tool.
Features real-time clipboard sync, automatic OTP detection and auto-copy,
one-key browser tab push, and peer-to-peer file transfer.

%prep
# Pre-compiled binary provided in SOURCES

%build
# Nothing to build; binary built prior to packaging

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_prefix}/lib/systemd/user

install -m 755 %{_sourcedir}/lcdrop %{buildroot}%{_bindir}/lcdrop
install -m 644 %{_sourcedir}/lcdrop.service %{buildroot}%{_prefix}/lib/systemd/user/lcdrop.service

%files
%{_bindir}/lcdrop
%{_prefix}/lib/systemd/user/lcdrop.service

%post
echo ""
echo "=========================================================="
echo "✓ LCDrop installed successfully!"
echo "To start LCDrop automatically in the background on login:"
echo "   systemctl --user enable --now lcdrop"
echo "=========================================================="
echo ""

%changelog
* Fri Oct 16 2026 Abhishek Kumar <abhishek@example.com> - 0.0.11-1
- Release version 0.0.11 with battery and call alerts
