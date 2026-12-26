# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-jsbi
Version:        4.3.2
Release:        %autorelease
Summary:        jsbi
License:        Apache-2.0
URL:            GoogleChromeLabs/jsbi
VCS:            git:GoogleChromeLabs/jsbi.git
#!RemoteAsset:  sha256:b46889de09ca34f5b35c60672c9c6b3b975c405b5459f3f762e981430e9db767
Source0:        https://registry.npmjs.org/jsbi/-/jsbi-4.3.2.tgz
Provides:       npm(jsbi) = 4.3.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
jsbi

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/jsbi/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/jsbi/package.json

%files
%{_prefix}/lib/node_modules/jsbi

%changelog
%autochangelog
