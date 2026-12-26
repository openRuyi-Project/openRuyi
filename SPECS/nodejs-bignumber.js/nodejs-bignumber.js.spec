# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-bignumber.js
Version:        9.3.1
Release:        %autorelease
Summary:        A library for arbitrary-precision decimal and non-decimal arithmetic
License:        MIT
URL:            https://github.com/MikeMcl/bignumber.js
VCS:            git:https://github.com/MikeMcl/bignumber.js.git
#!RemoteAsset:  sha256:3dd93ba8512af45ae5c49f05c9bdbe6c0947407264932b304a32f27a420da638
Source0:        https://registry.npmjs.org/bignumber.js/-/bignumber.js-9.3.1.tgz
Provides:       npm(bignumber.js) = 9.3.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A library for arbitrary-precision decimal and non-decimal arithmetic

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/bignumber.js/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/bignumber.js/package.json

%files
%{_prefix}/lib/node_modules/bignumber.js

%changelog
%autochangelog
