# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-img-sharp-libvips-linux-x64
Version:        1.3.4
Release:        %autorelease
Summary:        Prebuilt libvips and dependencies for use with sharp on Linux (glibc) x64
License:        LGPL-3.0-or-later
URL:            https://sharp.pixelplumbing.com
VCS:            git:https://github.com/lovell/sharp-libvips.git
#!RemoteAsset:  sha256:e371cb713fc8822c96a0d3fb60a3d092799d0aefab6d7f1fb3b72d8d75f1d109
Source0:        https://registry.npmjs.org/@img/sharp-libvips-linux-x64/-/sharp-libvips-linux-x64-1.3.4.tgz
Provides:       npm(@img/sharp-libvips-linux-x64) = 1.3.4
ExclusiveArch:  x86_64

BuildRequires:  nodejs
Requires:       nodejs

%description
Prebuilt libvips and dependencies for use with sharp on Linux (glibc) x64

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@img
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@img/sharp-libvips-linux-x64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@img/sharp-libvips-linux-x64/package.json

%files
%{_prefix}/lib/node_modules/@img/sharp-libvips-linux-x64

%changelog
%autochangelog
