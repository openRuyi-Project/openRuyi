# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-aws-sdk-middleware-eventstream
Version:        3.972.42
Release:        %autorelease
Summary:        @aws-sdk/middleware-eventstream
License:        Apache-2.0
URL:            https://github.com/aws/aws-sdk-js-v3
VCS:            git:https://github.com/aws/aws-sdk-js-v3.git
#!RemoteAsset:  sha256:519531f05fb7ea19e544fb4b179d35b5203358dd45329863c681e54cd62704c3
Source0:        https://registry.npmjs.org/@aws-sdk/middleware-eventstream/-/middleware-eventstream-3.972.42.tgz
Provides:       npm(@aws-sdk/middleware-eventstream) = 3.972.42
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@aws-sdk/types) = 3.975.2
BuildRequires:  npm(@smithy/core) = 3.43.3
BuildRequires:  npm(@smithy/types) = 4.21.0
BuildRequires:  npm(tslib) = 2.9.1
Requires:       npm(@aws-sdk/types) = 3.975.2
Requires:       npm(@smithy/core) = 3.43.3
Requires:       npm(@smithy/types) = 4.21.0
Requires:       npm(tslib) = 2.9.1

%description
@aws-sdk/middleware-eventstream

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/middleware-eventstream/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@aws-sdk/middleware-eventstream/package.json

%files
%{_prefix}/lib/node_modules/@aws-sdk/middleware-eventstream

%changelog
%autochangelog
