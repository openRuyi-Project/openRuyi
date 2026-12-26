# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-smithy-fetch-http-handler
Version:        5.8.1
Release:        %autorelease
Summary:        Provides a way to make requests
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-typescript
VCS:            git:https://github.com/smithy-lang/smithy-typescript.git
#!RemoteAsset:  sha256:b0cb6fc16658ac91def27ee320323d181f12daae243d465c05e2d59ac99c67e4
Source0:        https://registry.npmjs.org/@smithy/fetch-http-handler/-/fetch-http-handler-5.8.1.tgz
Provides:       npm(@smithy/fetch-http-handler) = 5.8.1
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
Provides a way to make requests

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@smithy
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@smithy/fetch-http-handler/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@smithy/fetch-http-handler/package.json

%files
%{_prefix}/lib/node_modules/@smithy/fetch-http-handler

%changelog
%autochangelog
