# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-node-pty
Version:        1.2.0~beta.15
Release:        %autorelease
Summary:        Fork pseudoterminals in Node.JS
License:        MIT
URL:            https://github.com/microsoft/node-pty
VCS:            git:https://github.com/microsoft/node-pty.git
#!RemoteAsset:  sha256:fd5615913623b84c0cf7c1930bafaf1776ed7ac893d5e210319657a32a48b57d
Source0:        https://registry.npmjs.org/node-pty/-/node-pty-1.2.0-beta.15.tgz
Provides:       npm(node-pty) = 1.2.0-beta.15
ExclusiveArch:  x86_64 riscv64

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(node-addon-api) = 7.1.1
Requires:       npm(node-addon-api) = 7.1.1

%description
Fork pseudoterminals in Node.JS

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/node-pty/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/node-pty/package.json

%files
%{_prefix}/lib/node_modules/node-pty

%changelog
%autochangelog
