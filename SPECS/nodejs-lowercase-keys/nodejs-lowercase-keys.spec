# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-lowercase-keys
Version:        3.0.0
Release:        %autorelease
Summary:        Lowercase the keys of an object
License:        MIT
URL:            sindresorhus/lowercase-keys
VCS:            git:sindresorhus/lowercase-keys.git
#!RemoteAsset:  sha256:76bff38db2b800f2b601938e3fd6fbad16fbead239248de4a6940154182e6765
Source0:        https://registry.npmjs.org/lowercase-keys/-/lowercase-keys-3.0.0.tgz
Provides:       npm(lowercase-keys) = 3.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Lowercase the keys of an object

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/lowercase-keys/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/lowercase-keys/package.json

%files
%{_prefix}/lib/node_modules/lowercase-keys

%changelog
%autochangelog
