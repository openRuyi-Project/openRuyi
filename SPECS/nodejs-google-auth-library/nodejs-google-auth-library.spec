# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-google-auth-library
Version:        10.9.1
Release:        %autorelease
Summary:        Google APIs Authentication Client Library for Node.js
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-node
VCS:            git:https://github.com/googleapis/google-cloud-node.git
#!RemoteAsset:  sha256:030d8247087adedebaab2f31bf57950a5b9e39a3dccbbe52cddc33efac2cd082
Source0:        https://registry.npmjs.org/google-auth-library/-/google-auth-library-10.9.1.tgz
Provides:       npm(google-auth-library) = 10.9.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(base64-js) = 1.5.1
BuildRequires:  npm(ecdsa-sig-formatter) = 1.0.11
BuildRequires:  npm(gaxios) = 7.3.1
BuildRequires:  npm(gcp-metadata) = 8.1.2
BuildRequires:  npm(google-logging-utils) = 1.1.3
BuildRequires:  npm(jws) = 4.0.1
Requires:       npm(base64-js) = 1.5.1
Requires:       npm(ecdsa-sig-formatter) = 1.0.11
Requires:       npm(gaxios) = 7.3.1
Requires:       npm(gcp-metadata) = 8.1.2
Requires:       npm(google-logging-utils) = 1.1.3
Requires:       npm(jws) = 4.0.1

%description
Google APIs Authentication Client Library for Node.js

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/google-auth-library/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/google-auth-library/package.json

%files
%{_prefix}/lib/node_modules/google-auth-library

%changelog
%autochangelog
