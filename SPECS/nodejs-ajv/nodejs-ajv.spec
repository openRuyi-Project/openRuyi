# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ajv
Version:        8.20.0
Release:        %autorelease
Summary:        Another JSON Schema Validator
License:        MIT
URL:            ajv-validator/ajv
VCS:            git:ajv-validator/ajv.git
#!RemoteAsset:  sha256:3fc6f6d100c38ba45273d0670e347cca86ab336640d62eec3b443c7fc9c32c28
Source0:        https://registry.npmjs.org/ajv/-/ajv-8.20.0.tgz
Provides:       npm(ajv) = 8.20.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(fast-deep-equal) = 3.1.3
BuildRequires:  npm(fast-uri) = 3.1.9
BuildRequires:  npm(json-schema-traverse) = 1.0.0
BuildRequires:  npm(require-from-string) = 2.0.2
Requires:       npm(fast-deep-equal) = 3.1.3
Requires:       npm(fast-uri) = 3.1.9
Requires:       npm(json-schema-traverse) = 1.0.0
Requires:       npm(require-from-string) = 2.0.2

%description
Another JSON Schema Validator

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ajv/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ajv/package.json

%files
%{_prefix}/lib/node_modules/ajv

%changelog
%autochangelog
