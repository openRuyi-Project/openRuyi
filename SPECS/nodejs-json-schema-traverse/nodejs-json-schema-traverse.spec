# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-json-schema-traverse
Version:        1.0.0
Release:        %autorelease
Summary:        Traverse JSON Schema passing each schema object to callback
License:        MIT
URL:            https://github.com/epoberezkin/json-schema-traverse
VCS:            git:https://github.com/epoberezkin/json-schema-traverse.git
#!RemoteAsset:  sha256:8c325c94f6db4e6a3fe1dcc2083ced792cef91443fac4dc372081e59609ecce7
Source0:        https://registry.npmjs.org/json-schema-traverse/-/json-schema-traverse-1.0.0.tgz
Provides:       npm(json-schema-traverse) = 1.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Traverse JSON Schema passing each schema object to callback

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/json-schema-traverse/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/json-schema-traverse/package.json

%files
%{_prefix}/lib/node_modules/json-schema-traverse

%changelog
%autochangelog
