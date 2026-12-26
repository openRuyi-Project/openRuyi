# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ms-2.0.0
Version:        2.0.0
Release:        %autorelease
Summary:        Tiny milisecond conversion utility
License:        MIT
URL:            zeit/ms
VCS:            git:zeit/ms.git
#!RemoteAsset:  sha256:c9e936d881e70402785d4447fe9a9ce4b95038cbe94fc3970af38ff65204fbb4
Source0:        https://registry.npmjs.org/ms/-/ms-2.0.0.tgz
Provides:       npm(ms) = 2.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Tiny milisecond conversion utility

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ms-2.0.0/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ms-2.0.0/package.json

%files
%{_prefix}/lib/node_modules/ms-2.0.0

%changelog
%autochangelog
