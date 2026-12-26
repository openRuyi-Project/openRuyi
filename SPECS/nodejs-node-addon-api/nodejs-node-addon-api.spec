# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-node-addon-api
Version:        7.1.1
Release:        %autorelease
Summary:        Node.js API (Node-API)
License:        MIT
URL:            https://github.com/nodejs/node-addon-api
VCS:            git:https://github.com/nodejs/node-addon-api.git
#!RemoteAsset:  sha256:085119ded39e8465c533a585cd7c0f37f7e38c2408cc1768b545d8c4ce881600
Source0:        https://registry.npmjs.org/node-addon-api/-/node-addon-api-7.1.1.tgz
Provides:       npm(node-addon-api) = 7.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Node.js API (Node-API)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/node-addon-api/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/node-addon-api/package.json

%files
%{_prefix}/lib/node_modules/node-addon-api

%changelog
%autochangelog
