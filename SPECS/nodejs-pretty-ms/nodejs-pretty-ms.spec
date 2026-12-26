# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-pretty-ms
Version:        9.3.1
Release:        %autorelease
Summary:        Convert milliseconds to a human readable string: `1337000000` → `15d 11h 23m 20s`
License:        MIT
URL:            sindresorhus/pretty-ms
VCS:            git:sindresorhus/pretty-ms.git
#!RemoteAsset:  sha256:4ba9e45c2bb3aa1f6a2e1d9e09dbc4d224ce0402d719fcf68aa55e4af0b0a12f
Source0:        https://registry.npmjs.org/pretty-ms/-/pretty-ms-9.3.1.tgz
Provides:       npm(pretty-ms) = 9.3.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(parse-ms) = 4.0.0
Requires:       npm(parse-ms) = 4.0.0

%description
Convert milliseconds to a human readable string: `1337000000` → `15d 11h 23m 20s`

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/pretty-ms/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/pretty-ms/package.json

%files
%{_prefix}/lib/node_modules/pretty-ms

%changelog
%autochangelog
