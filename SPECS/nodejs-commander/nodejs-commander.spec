# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-commander
Version:        15.1.0
Release:        %autorelease
Summary:        the complete solution for node.js command-line programs
License:        MIT
URL:            https://github.com/tj/commander.js
VCS:            git:https://github.com/tj/commander.js.git
#!RemoteAsset:  sha256:031cb080105bf5a712fdfe3161d339fe415ae1bc2abaec2b3194f1485e7a4a7b
Source0:        https://registry.npmjs.org/commander/-/commander-15.1.0.tgz
Provides:       npm(commander) = 15.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
the complete solution for node.js command-line programs

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/commander/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/commander/package.json

%files
%{_prefix}/lib/node_modules/commander

%changelog
%autochangelog
