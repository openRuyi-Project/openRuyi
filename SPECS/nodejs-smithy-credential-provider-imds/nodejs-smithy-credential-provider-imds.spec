# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-smithy-credential-provider-imds
Version:        4.6.0
Release:        %autorelease
Summary:        AWS credential provider that sources credentials from the EC2 instance metadata service and ECS container metadata service
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-typescript
VCS:            git:https://github.com/smithy-lang/smithy-typescript.git
#!RemoteAsset:  sha256:d91332c875740fec05ab48e244cc7741871a9e6ddc38a0c872d3939e79757dc9
Source0:        https://registry.npmjs.org/@smithy/credential-provider-imds/-/credential-provider-imds-4.6.0.tgz
Provides:       npm(@smithy/credential-provider-imds) = 4.6.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
AWS credential provider that sources credentials from the EC2 instance metadata service and ECS container metadata service

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@smithy
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@smithy/credential-provider-imds/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@smithy/credential-provider-imds/package.json

%files
%{_prefix}/lib/node_modules/@smithy/credential-provider-imds

%changelog
%autochangelog
