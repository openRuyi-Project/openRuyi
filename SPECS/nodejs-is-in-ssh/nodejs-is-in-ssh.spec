# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-is-in-ssh
Version:        1.0.0
Release:        %autorelease
Summary:        Check if the process is running in an SSH session
License:        MIT
URL:            sindresorhus/is-in-ssh
VCS:            git:sindresorhus/is-in-ssh.git
#!RemoteAsset:  sha256:14ae304eba1f3ec3135a463d0953e975ddd922238193ae50ece12790cfe3af20
Source0:        https://registry.npmjs.org/is-in-ssh/-/is-in-ssh-1.0.0.tgz
Provides:       npm(is-in-ssh) = 1.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Check if the process is running in an SSH session

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/is-in-ssh/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/is-in-ssh/package.json

%files
%{_prefix}/lib/node_modules/is-in-ssh

%changelog
%autochangelog
