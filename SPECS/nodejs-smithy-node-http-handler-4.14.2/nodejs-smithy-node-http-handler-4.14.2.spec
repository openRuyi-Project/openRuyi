# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-smithy-node-http-handler-4.14.2
Version:        4.14.2
Release:        %autorelease
Summary:        Provides a way to make requests
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-typescript
VCS:            git:https://github.com/smithy-lang/smithy-typescript.git
#!RemoteAsset:  sha256:ff35b641826004ebd87cde12479403e51556b32938c34191f9ff5e8ab6eac667
Source0:        https://registry.npmjs.org/@smithy/node-http-handler/-/node-http-handler-4.14.2.tgz
Provides:       npm(@smithy/node-http-handler) = 4.14.2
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
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/smithy-node-http-handler-4.14.2/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/smithy-node-http-handler-4.14.2/package.json

%files
%{_prefix}/lib/node_modules/smithy-node-http-handler-4.14.2

%changelog
%autochangelog
