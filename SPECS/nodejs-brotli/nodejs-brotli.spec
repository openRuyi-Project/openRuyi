# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-brotli
Version:        1.3.3
Release:        %autorelease
Summary:        A port of the Brotli compression algorithm as used in WOFF2
License:        MIT
URL:            https://github.com/devongovett/brotli.js
VCS:            git:https://github.com/devongovett/brotli.js.git
#!RemoteAsset:  sha256:cfb1cc006662f1f72b07809bca6098d1a0a40e998ba15dedadf44c1c36658512
Source0:        https://registry.npmjs.org/brotli/-/brotli-1.3.3.tgz
Provides:       npm(brotli) = 1.3.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(base64-js) = 1.5.1
Requires:       npm(base64-js) = 1.5.1

%description
A port of the Brotli compression algorithm as used in WOFF2

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/brotli/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/brotli/package.json

%files
%{_prefix}/lib/node_modules/brotli

%changelog
%autochangelog
