# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-get-stream
Version:        9.0.1
Release:        %autorelease
Summary:        Get a stream as a string, Buffer, ArrayBuffer or array
License:        MIT
URL:            sindresorhus/get-stream
VCS:            git:sindresorhus/get-stream.git
#!RemoteAsset:  sha256:93743e301cf67e1c1fb00998d0b638fd768dad8ceef58f2e0bc6820f41e1861f
Source0:        https://registry.npmjs.org/get-stream/-/get-stream-9.0.1.tgz
Provides:       npm(get-stream) = 9.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@sec-ant/readable-stream) = 0.4.1
BuildRequires:  npm(is-stream) = 4.0.1
Requires:       npm(@sec-ant/readable-stream) = 0.4.1
Requires:       npm(is-stream) = 4.0.1

%description
Get a stream as a string, Buffer, ArrayBuffer or array

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/get-stream/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/get-stream/package.json

%files
%{_prefix}/lib/node_modules/get-stream

%changelog
%autochangelog
