# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-smithy-node-http-handler-4.12.1
Version:        4.12.1
Release:        %autorelease
Summary:        Provides a way to make requests
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-typescript
VCS:            git:https://github.com/smithy-lang/smithy-typescript.git
#!RemoteAsset:  sha256:f837be7156d56a844ef21e38db074b7f2aac414727ca04613a399759a4fdc07a
Source0:        https://registry.npmjs.org/@smithy/node-http-handler/-/node-http-handler-4.12.1.tgz
Provides:       npm(@smithy/node-http-handler) = 4.12.1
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
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/smithy-node-http-handler-4.12.1/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/smithy-node-http-handler-4.12.1/package.json

%files
%{_prefix}/lib/node_modules/smithy-node-http-handler-4.12.1

%changelog
%autochangelog
