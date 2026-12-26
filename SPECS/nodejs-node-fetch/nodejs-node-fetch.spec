# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-node-fetch
Version:        3.3.2
Release:        %autorelease
Summary:        A light-weight module that brings Fetch API to node.js
License:        MIT
URL:            https://github.com/node-fetch/node-fetch
VCS:            git:https://github.com/node-fetch/node-fetch.git
#!RemoteAsset:  sha256:798800d33a7ac2bfb42655c66fc864a4b336bcc7d070226778c9c425366d6834
Source0:        https://registry.npmjs.org/node-fetch/-/node-fetch-3.3.2.tgz
Provides:       npm(node-fetch) = 3.3.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(data-uri-to-buffer) = 4.0.1
BuildRequires:  npm(fetch-blob) = 3.2.0
BuildRequires:  npm(formdata-polyfill) = 4.0.10
Requires:       npm(data-uri-to-buffer) = 4.0.1
Requires:       npm(fetch-blob) = 3.2.0
Requires:       npm(formdata-polyfill) = 4.0.10

%description
A light-weight module that brings Fetch API to node.js

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/node-fetch/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/node-fetch/package.json

%files
%{_prefix}/lib/node_modules/node-fetch

%changelog
%autochangelog
