# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-retry
Version:        0.13.1
Release:        %autorelease
Summary:        Abstraction for exponential and custom retry strategies for failed operations.
License:        MIT
URL:            https://github.com/tim-kos/node-retry
VCS:            git:https://github.com/tim-kos/node-retry.git
#!RemoteAsset:  sha256:3778ed0bd17dfedfbd5c173606e8a85bd1491f437c50773d7bc6d9b74a9a2c35
Source0:        https://registry.npmjs.org/retry/-/retry-0.13.1.tgz
Provides:       npm(retry) = 0.13.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Abstraction for exponential and custom retry strategies for failed operations.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/retry/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/retry/package.json

%files
%{_prefix}/lib/node_modules/retry

%changelog
%autochangelog
