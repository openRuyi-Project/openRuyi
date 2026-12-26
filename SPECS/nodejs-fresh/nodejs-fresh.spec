# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-fresh
Version:        2.0.0
Release:        %autorelease
Summary:        HTTP response freshness testing
License:        MIT
URL:            jshttp/fresh
VCS:            git:jshttp/fresh.git
#!RemoteAsset:  sha256:dc4c9725413760cf17cb2708277c1b7fa328a18756c9a9c3f856862260274c25
Source0:        https://registry.npmjs.org/fresh/-/fresh-2.0.0.tgz
Provides:       npm(fresh) = 2.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
HTTP response freshness testing

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/fresh/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/fresh/package.json

%files
%{_prefix}/lib/node_modules/fresh

%changelog
%autochangelog
