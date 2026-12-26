# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-vscode-ripgrep-linux-x64
Version:        1.18.0
Release:        %autorelease
Summary:        ripgrep binary for linux-x64 used by @vscode/ripgrep
License:        MIT
URL:            https://github.com/microsoft/vscode-ripgrep
VCS:            git:https://github.com/microsoft/vscode-ripgrep.git
#!RemoteAsset:  sha256:8cc06e25e29f9c258ee9a09eecd7707c1ea2e99d9e76151e53dbe39f8d6b4a09
Source0:        https://registry.npmjs.org/@vscode/ripgrep-linux-x64/-/ripgrep-linux-x64-1.18.0.tgz
Provides:       npm(@vscode/ripgrep-linux-x64) = 1.18.0
ExclusiveArch:  x86_64

BuildRequires:  nodejs
Requires:       nodejs

%description
ripgrep binary for linux-x64 used by @vscode/ripgrep

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@vscode
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@vscode/ripgrep-linux-x64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@vscode/ripgrep-linux-x64/package.json

%files
%{_prefix}/lib/node_modules/@vscode/ripgrep-linux-x64

%changelog
%autochangelog
