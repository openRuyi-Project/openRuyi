# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-inherits
Version:        2.0.4
Release:        %autorelease
Summary:        Browser-friendly inheritance fully compatible with standard node.js inherits()
License:        ISC
URL:            https://github.com/isaacs/inherits
VCS:            git:https://github.com/isaacs/inherits.git
#!RemoteAsset:  sha256:95fceb3c03df61dbb4f3b6517298923f81dfd0170e9ddd372e204af6ad5e937c
Source0:        https://registry.npmjs.org/inherits/-/inherits-2.0.4.tgz
Provides:       npm(inherits) = 2.0.4
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Browser-friendly inheritance fully compatible with standard node.js inherits()

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/inherits/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/inherits/package.json

%files
%{_prefix}/lib/node_modules/inherits

%changelog
%autochangelog
