# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-fetch-blob
Version:        3.2.0
Release:        %autorelease
Summary:        Blob & File implementation in Node.js, originally from node-fetch.
License:        MIT
URL:            https://github.com/node-fetch/fetch-blob
VCS:            git:https://github.com/node-fetch/fetch-blob.git
#!RemoteAsset:  sha256:2b4f4208389ad06812bbd129f037255dec1094d8a235c7dd04e2319e98389666
Source0:        https://registry.npmjs.org/fetch-blob/-/fetch-blob-3.2.0.tgz
Provides:       npm(fetch-blob) = 3.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(node-domexception) = 1.0.0
BuildRequires:  npm(web-streams-polyfill) = 3.3.3
Requires:       npm(node-domexception) = 1.0.0
Requires:       npm(web-streams-polyfill) = 3.3.3

%description
Blob & File implementation in Node.js, originally from node-fetch.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/fetch-blob/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/fetch-blob/package.json

%files
%{_prefix}/lib/node_modules/fetch-blob

%changelog
%autochangelog
