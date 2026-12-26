# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-negotiator-0.6.5
Version:        0.6.5
Release:        %autorelease
Summary:        HTTP content negotiation
License:        MIT
URL:            jshttp/negotiator
VCS:            git:jshttp/negotiator.git
#!RemoteAsset:  sha256:fb0277811fd8a1a9b2bc106df5d95ff8d42bc8884bd39d136c726d487a051d01
Source0:        https://registry.npmjs.org/negotiator/-/negotiator-0.6.5.tgz
Provides:       npm(negotiator) = 0.6.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
HTTP content negotiation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/negotiator-0.6.5/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/negotiator-0.6.5/package.json

%files
%{_prefix}/lib/node_modules/negotiator-0.6.5

%changelog
%autochangelog
