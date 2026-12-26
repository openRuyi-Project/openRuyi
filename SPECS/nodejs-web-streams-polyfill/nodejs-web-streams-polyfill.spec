# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-web-streams-polyfill
Version:        3.3.3
Release:        %autorelease
Summary:        Web Streams, based on the WHATWG spec reference implementation
License:        MIT
URL:            https://github.com/MattiasBuelens/web-streams-polyfill
VCS:            git:https://github.com/MattiasBuelens/web-streams-polyfill.git
#!RemoteAsset:  sha256:50dfaa712556631da8af84587203990ab2355146fbf6f6616d5decb7150ada78
Source0:        https://registry.npmjs.org/web-streams-polyfill/-/web-streams-polyfill-3.3.3.tgz
Provides:       npm(web-streams-polyfill) = 3.3.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Web Streams, based on the WHATWG spec reference implementation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/web-streams-polyfill/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/web-streams-polyfill/package.json

%files
%{_prefix}/lib/node_modules/web-streams-polyfill

%changelog
%autochangelog
