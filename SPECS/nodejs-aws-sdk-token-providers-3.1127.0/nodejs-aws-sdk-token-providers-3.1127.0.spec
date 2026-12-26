# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-token-providers-3.1127.0
Version:        3.1127.0
Release:        %autorelease
Summary:        A collection of token providers
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:b384c5990bbcbc8f9a51fd9e58b54d075121613d8ec373a12ab8adb9f18a1156
Source0:        https://registry.npmjs.org/@aws-sdk/token-providers/-/token-providers-3.1127.0.tgz
Provides:       npm(@aws-sdk/token-providers) = 3.1127.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/core) = 3.982.2
BuildRequires:  npm(@aws-sdk/nested-clients) = 3.998.10
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/core) = 3.982.2
Requires:       npm(@aws-sdk/nested-clients) = 3.998.10
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
A collection of token providers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/aws-sdk-token-providers-3.1127.0/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/aws-sdk-token-providers-3.1127.0/package.json

%files
%{_prefix}/lib/node_modules/aws-sdk-token-providers-3.1127.0

%changelog
%autochangelog
