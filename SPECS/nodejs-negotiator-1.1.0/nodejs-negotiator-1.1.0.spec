# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-negotiator-1.1.0
Version:        1.1.0
Release:        %autorelease
Summary:        HTTP content negotiation
License:        MIT
URL:            jshttp/negotiator
VCS:            git:jshttp/negotiator.git
#!RemoteAsset:  sha256:c794c02e6adab16039f80230a4d107bc531db424e7793f35a2b35292cc904b15
Source0:        https://registry.npmjs.org/negotiator/-/negotiator-1.1.0.tgz
Provides:       npm(negotiator) = 1.1.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(content-type) = 2.1.0
Requires:       npm(content-type) = 2.1.0

%description
HTTP content negotiation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/negotiator-1.1.0/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/negotiator-1.1.0/package.json

%files
%{_prefix}/lib/node_modules/negotiator-1.1.0

%changelog
%autochangelog
