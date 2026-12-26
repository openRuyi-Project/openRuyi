# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-wsl-utils
Version:        1.0.1
Release:        %autorelease
Summary:        Utilities for working with Windows Subsystem for Linux (WSL)
License:        MIT
URL:            sindresorhus/wsl-utils
VCS:            git:sindresorhus/wsl-utils.git
#!RemoteAsset:  sha256:eca6a09a17512048d0b68df2cb9e9a09356cbc57891d01d56658667af871b5fb
Source0:        https://registry.npmjs.org/wsl-utils/-/wsl-utils-1.0.1.tgz
Provides:       npm(wsl-utils) = 1.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(is-wsl) = 3.1.1
BuildRequires:  npm(powershell-utils) = 0.2.1
Requires:       npm(is-wsl) = 3.1.1
Requires:       npm(powershell-utils) = 0.2.1

%description
Utilities for working with Windows Subsystem for Linux (WSL)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/wsl-utils/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/wsl-utils/package.json

%files
%{_prefix}/lib/node_modules/wsl-utils

%changelog
%autochangelog
