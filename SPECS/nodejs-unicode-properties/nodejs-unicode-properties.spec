# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-unicode-properties
Version:        1.4.1
Release:        %autorelease
Summary:        Provides fast access to unicode character properties
License:        MIT
URL:            https://github.com/devongovett/unicode-properties
VCS:            git:https://github.com/devongovett/unicode-properties.git
#!RemoteAsset:  sha256:e4903b3de000f3d9bd4a5c887ca372db3d416921a0ec86404d6012457a622b60
Source0:        https://registry.npmjs.org/unicode-properties/-/unicode-properties-1.4.1.tgz
Provides:       npm(unicode-properties) = 1.4.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(base64-js) = 1.5.1
BuildRequires:  npm(unicode-trie) = 2.0.0
Requires:       npm(base64-js) = 1.5.1
Requires:       npm(unicode-trie) = 2.0.0

%description
Provides fast access to unicode character properties

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/unicode-properties/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/unicode-properties/package.json

%files
%{_prefix}/lib/node_modules/unicode-properties

%changelog
%autochangelog
