# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-vscode-ripgrep-linux-riscv64
Version:        1.18.0
Release:        %autorelease
Summary:        @vscode/ripgrep-linux-riscv64
License:        MIT
URL:            https://www.npmjs.com/package/@vscode/ripgrep-linux-riscv64
VCS:            git:https://www.npmjs.com/package/@vscode/ripgrep-linux-riscv64.git
#!RemoteAsset:  sha256:90dbb8baa06519181fb22b5458a642cdb87f894934c389f554c83e0825c1b697
Source0:        https://registry.npmjs.org/@vscode/ripgrep-linux-riscv64/-/ripgrep-linux-riscv64-1.18.0.tgz
Provides:       npm(@vscode/ripgrep-linux-riscv64) = 1.18.0
ExclusiveArch:  riscv64

BuildRequires:  nodejs
Requires:       nodejs

%description
@vscode/ripgrep-linux-riscv64

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@vscode
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@vscode/ripgrep-linux-riscv64/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@vscode/ripgrep-linux-riscv64/package.json

%files
%{_prefix}/lib/node_modules/@vscode/ripgrep-linux-riscv64

%changelog
%autochangelog
