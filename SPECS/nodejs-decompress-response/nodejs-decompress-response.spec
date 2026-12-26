# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-decompress-response
Version:        10.0.0
Release:        %autorelease
Summary:        Decompress a HTTP response if needed
License:        MIT
URL:            sindresorhus/decompress-response
VCS:            git:sindresorhus/decompress-response.git
#!RemoteAsset:  sha256:f06591bc0ef02fc12c431c28c555b23ed7ecaf4189586e1a5dab1c15a51b048e
Source0:        https://registry.npmjs.org/decompress-response/-/decompress-response-10.0.0.tgz
Provides:       npm(decompress-response) = 10.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(mimic-response) = 4.0.0
Requires:       npm(mimic-response) = 4.0.0

%description
Decompress a HTTP response if needed

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/decompress-response/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/decompress-response/package.json

%files
%{_prefix}/lib/node_modules/decompress-response

%changelog
%autochangelog
