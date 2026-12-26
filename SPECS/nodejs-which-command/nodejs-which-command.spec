# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-which-command
Version:        0.1.0
Release:        %autorelease
Summary:        Find the absolute path to a command's executable, like the Unix `which` command
License:        MIT
URL:            sindresorhus/which-command
VCS:            git:sindresorhus/which-command.git
#!RemoteAsset:  sha256:6ac4b1d9398ee0fd6b9321ae6f55dc515ec03f08f0f8e360929db3728d09ec45
Source0:        https://registry.npmjs.org/which-command/-/which-command-0.1.0.tgz
Provides:       npm(which-command) = 0.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Find the absolute path to a command's executable, like the Unix `which` command

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/which-command/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/which-command/package.json

%files
%{_prefix}/lib/node_modules/which-command

%changelog
%autochangelog
