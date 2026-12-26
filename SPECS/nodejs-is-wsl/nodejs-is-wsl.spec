# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-is-wsl
Version:        3.1.1
Release:        %autorelease
Summary:        Check if the process is running inside Windows Subsystem for Linux (Bash on Windows)
License:        MIT
URL:            sindresorhus/is-wsl
VCS:            git:sindresorhus/is-wsl.git
#!RemoteAsset:  sha256:8120c31270a7fa48b77794d5eee0b79c937375a6b329b91aeb955758ed47f355
Source0:        https://registry.npmjs.org/is-wsl/-/is-wsl-3.1.1.tgz
Provides:       npm(is-wsl) = 3.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(is-inside-container) = 1.0.0
Requires:       npm(is-inside-container) = 1.0.0

%description
Check if the process is running inside Windows Subsystem for Linux (Bash on Windows)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/is-wsl/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/is-wsl/package.json

%files
%{_prefix}/lib/node_modules/is-wsl

%changelog
%autochangelog
