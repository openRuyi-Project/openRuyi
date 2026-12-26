# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-vscode-ripgrep
Version:        1.18.0
Release:        %autorelease
Summary:        A module for using ripgrep in a Node project
License:        MIT
URL:            https://github.com/microsoft/vscode-ripgrep
VCS:            git:https://github.com/microsoft/vscode-ripgrep.git
#!RemoteAsset:  sha256:d9677700d668a961326cfaeee32498fb694fc9e2e17e664b387af2d600adb3a6
Source0:        https://registry.npmjs.org/@vscode/ripgrep/-/ripgrep-1.18.0.tgz
Provides:       npm(@vscode/ripgrep) = 1.18.0
ExclusiveArch:  x86_64 riscv64

BuildRequires:  nodejs
Requires:       nodejs

%ifarch x86_64
BuildRequires:  npm(@vscode/ripgrep-linux-x64) = 1.18.0
Requires:       npm(@vscode/ripgrep-linux-x64) = 1.18.0
%endif

%ifarch riscv64
BuildRequires:  npm(@vscode/ripgrep-linux-riscv64) = 1.18.0
Requires:       npm(@vscode/ripgrep-linux-riscv64) = 1.18.0
%endif

%description
A module for using ripgrep in a Node project

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@vscode
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@vscode/ripgrep/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@vscode/ripgrep/package.json

%files
%{_prefix}/lib/node_modules/@vscode/ripgrep

%changelog
%autochangelog
