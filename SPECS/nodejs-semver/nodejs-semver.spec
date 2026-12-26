# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-semver
Version:        7.8.6
Release:        %autorelease
Summary:        The semantic version parser used by npm.
License:        ISC
URL:            https://github.com/npm/node-semver
VCS:            git:https://github.com/npm/node-semver.git
#!RemoteAsset:  sha256:18c15e96556f057b48514d8fb65205d2ffcd0b2492129ee6fc2e7c94a4da71e6
Source0:        https://registry.npmjs.org/semver/-/semver-7.8.6.tgz
Provides:       npm(semver) = 7.8.6
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
The semantic version parser used by npm.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/semver/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/semver/package.json

%files
%{_prefix}/lib/node_modules/semver

%changelog
%autochangelog
