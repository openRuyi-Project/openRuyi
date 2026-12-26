# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-js-tokens
Version:        4.0.0
Release:        %autorelease
Summary:        A regex that tokenizes JavaScript.
License:        MIT
URL:            lydell/js-tokens
VCS:            git:lydell/js-tokens.git
#!RemoteAsset:  sha256:87fb2c951d51aa0127dddf716fea2825d6a11e012741d61b8988dbb1180defb9
Source0:        https://registry.npmjs.org/js-tokens/-/js-tokens-4.0.0.tgz
Provides:       npm(js-tokens) = 4.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A regex that tokenizes JavaScript.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/js-tokens/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/js-tokens/package.json

%files
%{_prefix}/lib/node_modules/js-tokens

%changelog
%autochangelog
