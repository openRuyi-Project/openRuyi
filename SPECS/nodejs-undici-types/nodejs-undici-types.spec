# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-undici-types
Version:        8.9.0
Release:        %autorelease
Summary:        A stand-alone types package for Undici
License:        MIT
URL:            https://github.com/nodejs/undici
VCS:            git:https://github.com/nodejs/undici.git
#!RemoteAsset:  sha256:b33d34956508369267c64e04223191f1a69652ca7f5bcd7e60c713667dfbda58
Source0:        https://registry.npmjs.org/undici-types/-/undici-types-8.9.0.tgz
Provides:       npm(undici-types) = 8.9.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A stand-alone types package for Undici

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/undici-types/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/undici-types/package.json

%files
%{_prefix}/lib/node_modules/undici-types

%changelog
%autochangelog
