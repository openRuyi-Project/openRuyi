# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-standard-schema-spec
Version:        1.1.0
Release:        %autorelease
Summary:        A family of specs for interoperable TypeScript
License:        MIT
URL:            https://github.com/standard-schema/standard-schema
VCS:            git:https://github.com/standard-schema/standard-schema.git
#!RemoteAsset:  sha256:a4c7c3f96b20ead32b24c500f254fb4ca39d9090882d8d02e365cb848d9710be
Source0:        https://registry.npmjs.org/@standard-schema/spec/-/spec-1.1.0.tgz
Provides:       npm(@standard-schema/spec) = 1.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A family of specs for interoperable TypeScript

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@standard-schema
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@standard-schema/spec/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@standard-schema/spec/package.json

%files
%{_prefix}/lib/node_modules/@standard-schema/spec

%changelog
%autochangelog
