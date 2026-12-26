# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-p-retry
Version:        4.6.2
Release:        %autorelease
Summary:        Retry a promise-returning or async function
License:        MIT
URL:            sindresorhus/p-retry
VCS:            git:sindresorhus/p-retry.git
#!RemoteAsset:  sha256:7d37819cd5d1269a4a9971e16e79a417c6cdf4fd3118e4953aa527ea60e88d59
Source0:        https://registry.npmjs.org/p-retry/-/p-retry-4.6.2.tgz
Provides:       npm(p-retry) = 4.6.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@types/retry) = 0.12.0
BuildRequires:  npm(retry) = 0.13.1
Requires:       npm(@types/retry) = 0.12.0
Requires:       npm(retry) = 0.13.1

%description
Retry a promise-returning or async function

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/p-retry/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/p-retry/package.json

%files
%{_prefix}/lib/node_modules/p-retry

%changelog
%autochangelog
