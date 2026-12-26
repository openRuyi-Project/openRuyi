# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-trajectory
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Trajectory event ledger and timing overview with live tool-result inspection
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:cadf4a492ffb0fa8cdc4ce3752c1c3eebc660c2772995591c698cb87148471f8
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-trajectory/-/dsh-client-ui-trajectory-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-trajectory) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Trajectory event ledger and timing overview with live tool-result inspection

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-trajectory/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-trajectory/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-trajectory

%changelog
%autochangelog
