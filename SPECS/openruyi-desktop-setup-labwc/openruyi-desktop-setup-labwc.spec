# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           openruyi-desktop-setup-labwc
Version:        20261222
Release:        %autorelease
Summary:        Preset labwc configuration for openRuyi desktop user
License:        MIT
BuildArch:      noarch
VCS:            git:https://github.com/openRuyi-Project/openruyi-desktop-setup-labwc
#!RemoteAsset:  sha256:1c52811de142f7b7fd21803b0304ccd653f8129d3108f7767a509807b0fff57a
Source0:        https://github.com/openRuyi-Project/openruyi-desktop-setup-labwc/archive/refs/tags/%{version}.tar.gz

BuildRequires:  systemd-rpm-macros

Requires:       labwc >= 0.20
Requires:       systemd
Requires:       noctalia >= 5.7.0
Requires:       foot

%description
System-wide labwc defaults for openRuyi, with Noctalia providing the
panel, launcher, notifications and desktop wallpaper.

%prep
%autosetup

%build

%install
install -Dpm 0644 openruyi.png %{buildroot}%{_datadir}/%{name}/labwc/openruyi.png
install -Dpm 0644 noctalia/10-openruyi.toml %{buildroot}%{_sysconfdir}/xdg/noctalia/10-openruyi.toml
install -d %{buildroot}%{_sysconfdir}/xdg/labwc
install -pm 0644 rc.xml menu.xml %{buildroot}%{_sysconfdir}/xdg/labwc/
install -pm 0755 autostart shutdown %{buildroot}%{_sysconfdir}/xdg/labwc/
install -Dpm 0644 systemd/waybar.service.d/50-openruyi-labwc.conf \
    %{buildroot}%{_userunitdir}/waybar.service.d/50-openruyi-labwc.conf

%check
sh -n autostart
sh -n shutdown
grep -Fq 'noctalia msg panel-open launcher' menu.xml
grep -Fq 'path = "%{_datadir}/%{name}/labwc/openruyi.png"' noctalia/10-openruyi.toml
test -s %{buildroot}%{_datadir}/%{name}/labwc/openruyi.png

%files
%{_datadir}/%{name}/
%config(noreplace) %{_sysconfdir}/xdg/noctalia/10-openruyi.toml
%dir %{_sysconfdir}/xdg/labwc
%config(noreplace) %{_sysconfdir}/xdg/labwc/rc.xml
%config %{_sysconfdir}/xdg/labwc/menu.xml
%config %{_sysconfdir}/xdg/labwc/autostart
%config %{_sysconfdir}/xdg/labwc/shutdown
%dir %{_userunitdir}/waybar.service.d
%{_userunitdir}/waybar.service.d/50-openruyi-labwc.conf

%changelog
%autochangelog
