# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-gaxios
Version:        7.3.1
Release:        %autorelease
Summary:        A simple common HTTP client specifically for Google APIs and services.
License:        Apache-2.0
URL:            https://github.com/googleapis/google-cloud-node
VCS:            git:https://github.com/googleapis/google-cloud-node.git
#!RemoteAsset:  sha256:7845c916900a30d1ce35876f109a37291c3ea04c15556d1a0b13807e5ffbcdaf
Source0:        https://registry.npmjs.org/gaxios/-/gaxios-7.3.1.tgz
Provides:       npm(gaxios) = 7.3.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(extend) = 3.0.2
BuildRequires:  npm(https-proxy-agent) = 7.0.6
BuildRequires:  npm(node-fetch) = 3.3.2
Requires:       npm(extend) = 3.0.2
Requires:       npm(https-proxy-agent) = 7.0.6
Requires:       npm(node-fetch) = 3.3.2

%description
A simple common HTTP client specifically for Google APIs and services.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/gaxios/
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/gaxios/node_modules
ln -s %{_prefix}/lib/node_modules/https-proxy-agent-7.0.6 %{buildroot}%{_prefix}/lib/node_modules/gaxios/node_modules/https-proxy-agent

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/gaxios/package.json

%files
%{_prefix}/lib/node_modules/gaxios

%changelog
%autochangelog
