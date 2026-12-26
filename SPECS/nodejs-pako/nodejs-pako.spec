# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-pako
Version:        0.2.9
Release:        %autorelease
Summary:        zlib port to javascript - fast, modularized, with browser support
License:        MIT
URL:            nodeca/pako
VCS:            git:nodeca/pako.git
#!RemoteAsset:  sha256:f02552f28a74c2e16dfc3fbffac191ce3111540bb71850a057f5bb50d86d5428
Source0:        https://registry.npmjs.org/pako/-/pako-0.2.9.tgz
Provides:       npm(pako) = 0.2.9
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
zlib port to javascript - fast, modularized, with browser support

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/pako/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/pako/package.json

%files
%{_prefix}/lib/node_modules/pako

%changelog
%autochangelog
