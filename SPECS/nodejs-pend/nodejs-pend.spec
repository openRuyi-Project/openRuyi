# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-pend
Version:        1.2.0
Release:        %autorelease
Summary:        dead-simple optimistic async helper
License:        MIT
URL:            https://github.com/andrewrk/node-pend
VCS:            git:https://github.com/andrewrk/node-pend.git
#!RemoteAsset:  sha256:e04940198d0423c7f7d3292136f5703c56635546aa6b80ab7f99c93b1982dd60
Source0:        https://registry.npmjs.org/pend/-/pend-1.2.0.tgz
Provides:       npm(pend) = 1.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
dead-simple optimistic async helper

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/pend/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/pend/package.json

%files
%{_prefix}/lib/node_modules/pend

%changelog
%autochangelog
