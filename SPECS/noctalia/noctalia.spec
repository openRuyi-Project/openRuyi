# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Kiritake Kumi <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           noctalia
Version:        5.7.0
Release:        %autorelease
Summary:        A sleek, customizable desktop shell crafted for Wayland
# The protocol XML files add BSD-3-Clause, HPND-sell-variant, and LGPL-2.1-or-later.
License:        MIT AND Apache-2.0 AND BSD-3-Clause AND HPND-sell-variant AND LGPL-2.1-or-later
URL:            https://github.com/noctalia-dev/noctalia
#!RemoteAsset:  sha256:994d8c33051bc7abac63196e308ea668210d87cf41d7f4bbc408d5d371e37457
Source0:        https://github.com/noctalia-dev/noctalia/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    meson

BuildOption(conf):  -Dtests=enabled

BuildRequires:  dbus-tools
BuildRequires:  desktop-file-utils
# The Pango text layout tests use Noto fonts, as in upstream CI.
BuildRequires:  fonts-noto
BuildRequires:  git-core
BuildRequires:  meson >= 1.1
BuildRequires:  openssl
BuildRequires:  python3
BuildRequires:  stb-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(cairo-ft)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(jemalloc)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libical)
BuildRequires:  pkgconfig(libjxl)
BuildRequires:  pkgconfig(libjxl_threads)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libqalculate)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libsecret-1) >= 0.20
BuildRequires:  pkgconfig(libsodium) >= 1.0.18
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libwebpdemux)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(md4c)
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(pam)
BuildRequires:  pkgconfig(pango) >= 1.50
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(polkit-agent-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(sdbus-c++)
BuildRequires:  pkgconfig(sndfile)
BuildRequires:  pkgconfig(tomlplusplus)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(wireplumber-0.5)
BuildRequires:  pkgconfig(xkbcommon)

# Upstream uses these bundled libraries as a set.
Provides:       bundled(fzy) = 1.1
Provides:       bundled(luau) = 0.742
Provides:       bundled(material-color-utilities) = 1a34bd2
Provides:       bundled(wuffs) = 0.4.0~alpha.9

Recommends:     git-core
Recommends:     libheif
Requires:       hicolor-icon-theme
Requires:       pipewire
Requires:       wireplumber
# The lock-screen helper uses the system's login PAM service.
Requires:       %{_sysconfdir}/pam.d/login

%description
Noctalia is a native Wayland desktop shell with a panel, dock, launcher,
notification daemon, lock screen, wallpaper manager, and settings interface.

%prep -a
cp -p lib/third_party/wuffs/LICENSE-APACHE LICENSE.wuffs-apache
cp -p lib/third_party/wuffs/LICENSE-MIT LICENSE.wuffs-mit
cp -p third_party/fzy/LICENSE LICENSE.fzy
cp -p third_party/luau/LICENSE.txt LICENSE.luau
cp -p third_party/luau/lua_LICENSE.txt LICENSE.lua
cp -p third_party/material_color_utilities/LICENSE LICENSE.material-color-utilities

%install -a
install -d %{buildroot}%{_sysconfdir}/xdg/noctalia
install -Dpm 0644 %{buildroot}%{_datadir}/noctalia/assets/noctalia.service \
    %{buildroot}%{_userunitdir}/noctalia.service
install -d %{buildroot}%{_datadir}/bash-completion/completions
install -d %{buildroot}%{_datadir}/fish/vendor_completions.d
install -d %{buildroot}%{_datadir}/zsh/site-functions
%{buildroot}%{_bindir}/noctalia completions bash > %{buildroot}%{_datadir}/bash-completion/completions/noctalia
%{buildroot}%{_bindir}/noctalia completions fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/noctalia.fish
%{buildroot}%{_bindir}/noctalia completions zsh > %{buildroot}%{_datadir}/zsh/site-functions/_noctalia

%check -a
desktop-file-validate %{buildroot}%{_datadir}/applications/dev.noctalia.Noctalia.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/dev.noctalia.Noctalia.Annotator.desktop

%files
%doc README.md
%license LICENSE LICENSE.*
%license lib/assets/fonts/tabler-icons-license.txt
%{_bindir}/noctalia
%dir %{_sysconfdir}/xdg/noctalia
%dir %{_libexecdir}/noctalia
%{_libexecdir}/noctalia/noctalia-pam-helper
%{_datadir}/noctalia/
%{_datadir}/applications/dev.noctalia.Noctalia.desktop
%{_datadir}/applications/dev.noctalia.Noctalia.Annotator.desktop
%{_datadir}/bash-completion/completions/noctalia
%{_datadir}/fish/vendor_completions.d/noctalia.fish
%{_datadir}/icons/hicolor/scalable/apps/noctalia.svg
%{_datadir}/zsh/site-functions/_noctalia
%{_userunitdir}/noctalia.service

%changelog
%autochangelog
