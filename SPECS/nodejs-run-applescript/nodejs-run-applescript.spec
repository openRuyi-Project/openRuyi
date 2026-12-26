# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-run-applescript
Version:        7.1.0
Release:        %autorelease
Summary:        Run AppleScript and get the result
License:        MIT
URL:            sindresorhus/run-applescript
VCS:            git:sindresorhus/run-applescript.git
#!RemoteAsset:  sha256:a783a27f6ccff1f39a92968f7e831e54b10eb992bb6322331dbe9a5c4eae31d3
Source0:        https://registry.npmjs.org/run-applescript/-/run-applescript-7.1.0.tgz
Provides:       npm(run-applescript) = 7.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Run AppleScript and get the result

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/run-applescript/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/run-applescript/package.json

%files
%{_prefix}/lib/node_modules/run-applescript

%changelog
%autochangelog
