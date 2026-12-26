# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-anonymous-user-id
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Shared anonymous user identity for DeepSeek Harness telemetry and feedback correlation
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9c2a14af01758ae622e7830771445a23d07fd064c919d9d3ee345d50d48b491c
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-anonymous-user-id/-/dsh-anonymous-user-id-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-anonymous-user-id) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Shared anonymous user identity for DeepSeek Harness telemetry and feedback correlation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-anonymous-user-id/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-anonymous-user-id/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-anonymous-user-id

%changelog
%autochangelog
