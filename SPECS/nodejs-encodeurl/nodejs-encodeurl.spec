# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-encodeurl
Version:        2.0.3
Release:        %autorelease
Summary:        Encode a URL to a percent-encoded form, excluding already-encoded sequences
License:        MIT
URL:            pillarjs/encodeurl
VCS:            git:pillarjs/encodeurl.git
#!RemoteAsset:  sha256:fedd83907c5d2f984ae99dc2ded5a403ff08faffc5f6abfb89644dd0bead53df
Source0:        https://registry.npmjs.org/encodeurl/-/encodeurl-2.0.3.tgz
Provides:       npm(encodeurl) = 2.0.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Encode a URL to a percent-encoded form, excluding already-encoded sequences

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/encodeurl/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/encodeurl/package.json

%files
%{_prefix}/lib/node_modules/encodeurl

%changelog
%autochangelog
