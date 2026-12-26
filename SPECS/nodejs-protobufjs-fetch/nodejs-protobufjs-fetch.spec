# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-protobufjs-fetch
Version:        1.1.1
Release:        %autorelease
Summary:        Fetches the contents of a file accross node and browsers.
License:        BSD-3-Clause
URL:            https://github.com/dcodeIO/protobuf.js
VCS:            git:https://github.com/dcodeIO/protobuf.js.git
#!RemoteAsset:  sha256:fe7880c5cbdf63bd88ca4cbf80961c54a09c21449f37466480542a61b8f55c5a
Source0:        https://registry.npmjs.org/@protobufjs/fetch/-/fetch-1.1.1.tgz
Provides:       npm(@protobufjs/fetch) = 1.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@protobufjs/aspromise) = 1.1.2
Requires:       npm(@protobufjs/aspromise) = 1.1.2

%description
Fetches the contents of a file accross node and browsers.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@protobufjs
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/fetch/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@protobufjs/fetch/package.json

%files
%{_prefix}/lib/node_modules/@protobufjs/fetch

%changelog
%autochangelog
