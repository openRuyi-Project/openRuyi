# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-schemastery
Version:        3.20.1
Release:        %autorelease
Summary:        Type driven schema validator
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:c3587f627541900ae039b5f410788e1811a77302ccb121969a719d406e8468d1
Source0:        https://registry.npmjs.org/@deepseek-ai/schemastery/-/schemastery-3.20.1.tgz
Provides:       npm(@deepseek-ai/schemastery) = 3.20.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@standard-schema/spec) = 1.1.0
BuildRequires:  npm(@deepseek-ai/cosmokit) = 1.10.1
Requires:       npm(@standard-schema/spec) = 1.1.0
Requires:       npm(@deepseek-ai/cosmokit) = 1.10.1

%description
Type driven schema validator

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/schemastery/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/schemastery/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/schemastery

%changelog
%autochangelog
