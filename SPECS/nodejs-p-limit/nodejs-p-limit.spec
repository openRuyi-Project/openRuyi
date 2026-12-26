# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-p-limit
Version:        7.3.3
Release:        %autorelease
Summary:        Run multiple promise-returning & async functions with limited concurrency
License:        MIT
URL:            sindresorhus/p-limit
VCS:            git:sindresorhus/p-limit.git
#!RemoteAsset:  sha256:bb59128efcda65da8ad7640d9abd9621c678ad6dd5515e09f7a69c76e508cf82
Source0:        https://registry.npmjs.org/p-limit/-/p-limit-7.3.3.tgz
Provides:       npm(p-limit) = 7.3.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(yocto-queue) = 1.2.2
Requires:       npm(yocto-queue) = 1.2.2

%description
Run multiple promise-returning & async functions with limited concurrency

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/p-limit/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/p-limit/package.json

%files
%{_prefix}/lib/node_modules/p-limit

%changelog
%autochangelog
