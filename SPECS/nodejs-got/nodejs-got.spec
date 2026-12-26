# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-got
Version:        14.6.6
Release:        %autorelease
Summary:        Human-friendly and powerful HTTP request library for Node.js
License:        MIT
URL:            sindresorhus/got
VCS:            git:sindresorhus/got.git
#!RemoteAsset:  sha256:dc8ab2b86e68f28694dcfd353c87f437102a25795908e743aee240017d5bb29e
Source0:        https://registry.npmjs.org/got/-/got-14.6.6.tgz
Provides:       npm(got) = 14.6.6
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@sindresorhus/is) = 7.2.0
BuildRequires:  npm(byte-counter) = 0.1.0
BuildRequires:  npm(cacheable-lookup) = 7.0.0
BuildRequires:  npm(cacheable-request) = 13.0.19
BuildRequires:  npm(decompress-response) = 10.0.0
BuildRequires:  npm(form-data-encoder) = 4.1.0
BuildRequires:  npm(http2-wrapper) = 2.2.4
BuildRequires:  npm(keyv) = 5.6.0
BuildRequires:  npm(lowercase-keys) = 3.0.0
BuildRequires:  npm(p-cancelable) = 4.0.1
BuildRequires:  npm(responselike) = 4.0.2
BuildRequires:  npm(type-fest) = 4.41.0
Requires:       npm(@sindresorhus/is) = 7.2.0
Requires:       npm(byte-counter) = 0.1.0
Requires:       npm(cacheable-lookup) = 7.0.0
Requires:       npm(cacheable-request) = 13.0.19
Requires:       npm(decompress-response) = 10.0.0
Requires:       npm(form-data-encoder) = 4.1.0
Requires:       npm(http2-wrapper) = 2.2.4
Requires:       npm(keyv) = 5.6.0
Requires:       npm(lowercase-keys) = 3.0.0
Requires:       npm(p-cancelable) = 4.0.1
Requires:       npm(responselike) = 4.0.2
Requires:       npm(type-fest) = 4.41.0

%description
Human-friendly and powerful HTTP request library for Node.js

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/got/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/got/package.json

%files
%{_prefix}/lib/node_modules/got

%changelog
%autochangelog
