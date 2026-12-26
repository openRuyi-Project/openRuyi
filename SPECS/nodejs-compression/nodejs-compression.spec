# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-compression
Version:        1.8.2
Release:        %autorelease
Summary:        Node.js compression middleware
License:        MIT
URL:            expressjs/compression
VCS:            git:expressjs/compression.git
#!RemoteAsset:  sha256:4b5e07271e30dc548771d54791fa81a4cc79209806cba1379e0a55c90f90bbd2
Source0:        https://registry.npmjs.org/compression/-/compression-1.8.2.tgz
Provides:       npm(compression) = 1.8.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(bytes) = 3.1.2
BuildRequires:  npm(compressible) = 2.0.18
BuildRequires:  npm(debug) = 2.6.9
BuildRequires:  npm(destroy) = 1.2.0
BuildRequires:  npm(negotiator) = 0.6.5
BuildRequires:  npm(on-headers) = 1.1.0
BuildRequires:  npm(safe-buffer) = 5.2.1
BuildRequires:  npm(vary) = 1.1.2
Requires:       npm(bytes) = 3.1.2
Requires:       npm(compressible) = 2.0.18
Requires:       npm(debug) = 2.6.9
Requires:       npm(destroy) = 1.2.0
Requires:       npm(negotiator) = 0.6.5
Requires:       npm(on-headers) = 1.1.0
Requires:       npm(safe-buffer) = 5.2.1
Requires:       npm(vary) = 1.1.2

%description
Node.js compression middleware

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/compression/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/compression/node_modules
ln -s %{_prefix}/lib/node_modules/debug-2.6.9 %{buildroot}%{_prefix}/lib/node_modules/compression/node_modules/debug
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/compression/node_modules
ln -s %{_prefix}/lib/node_modules/negotiator-0.6.5 %{buildroot}%{_prefix}/lib/node_modules/compression/node_modules/negotiator

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/compression/package.json

%files
%{_prefix}/lib/node_modules/compression

%changelog
%autochangelog
