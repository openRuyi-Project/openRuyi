# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-powershell-utils
Version:        0.2.1
Release:        %autorelease
Summary:        Utilities for executing PowerShell commands
License:        MIT
URL:            sindresorhus/powershell-utils
VCS:            git:sindresorhus/powershell-utils.git
#!RemoteAsset:  sha256:62856e8344e3f80a9a525c68ab29bfaed633144b14b8b996d174129523f604a8
Source0:        https://registry.npmjs.org/powershell-utils/-/powershell-utils-0.2.1.tgz
Provides:       npm(powershell-utils) = 0.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Utilities for executing PowerShell commands

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/powershell-utils/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/powershell-utils/package.json

%files
%{_prefix}/lib/node_modules/powershell-utils

%changelog
%autochangelog
