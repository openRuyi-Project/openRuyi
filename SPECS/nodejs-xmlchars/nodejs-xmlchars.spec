# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-xmlchars
Version:        2.2.0
Release:        %autorelease
Summary:        Utilities for determining if characters belong to character classes defined by the XML specs.
License:        MIT
URL:            https://github.com/lddubeau/xmlchars
VCS:            git:https://github.com/lddubeau/xmlchars.git
#!RemoteAsset:  sha256:27287228ff09f3c1d6bb92d279712f566c5a35c55a56dcabeeb7a340c9870351
Source0:        https://registry.npmjs.org/xmlchars/-/xmlchars-2.2.0.tgz
Provides:       npm(xmlchars) = 2.2.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Utilities for determining if characters belong to character classes defined by the XML specs.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/xmlchars/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/xmlchars/package.json

%files
%{_prefix}/lib/node_modules/xmlchars

%changelog
%autochangelog
